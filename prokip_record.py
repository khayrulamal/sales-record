#!/usr/bin/env python3
"""Record sales in Prokip from an extraction picture. No extra packages needed.

Commands
  find TERM [TERM ...] [--store tanke]  Show products that match each TERM.
  post spec.json [spec.json ...] [--yes]
                                   Record the sales. Without --yes it only shows
                                   what it will post.
  edit spec.json [spec.json ...] [--yes]
                                   Add confirmed lines to an existing invoice.
                                   The spec needs sell_id (the /sells/<id> number) and lines.
  list 2026-12-12 [--store tanke]  Show the invoices already made that day.

  All terms or spec files in one run share a single Prokip login.

Login
  The script reads PROKIP_USER and PROKIP_PASS from the environment. If they are
  not set, it reads a file named .prokip-login next to this script: username on
  line 1, password on line 2. If that file is missing, it asks for both.

Spec file (one for every invoice run)
  {
    "store": "Tanke",                    // tanke | unilorin | extra | special
    "date": "12/12/2026 21:05",          // month/day/year hour:minute
    "payment": "other",                  // cash | card | bank_transfer | other
    "note": "Tanke 12 Dec sales",
    "lines": [
      {"item": "Noor Iman 100ml", "qty": 1, "price": 10000},
      {"item": "Summer Scents 25ml", "qty": 1, "price": 3400, "variation_id": 4612867},
      {"item": "Desert Supremacy 50ml", "qty": 1, "price": 10000, "store": "extra"}
    ]
  }

  "item" is the name you search for. If the search finds more than one product,
  the script stops and lists them; add "variation_id" to the line and run again.
  "store" on a line overrides the top-level store (Tanke rows sold from Extra
  Goods). The price you give is the price on the invoice, as written on paper.
"""

import getpass
import html as htmllib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar

BASE = "https://app.prokip.africa"
STORES = {"tanke": "18701", "unilorin": "19296", "extra": "28229", "special": "28663"}
STORE_NAMES = {"18701": "Tanke", "19296": "Unilorin", "28229": "Extra Goods", "28663": "Special Goods"}
WALK_IN_CONTACT = "1498157"
HERE = os.path.dirname(os.path.abspath(__file__))
jar = CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
opener.addheaders = [("User-Agent", "Mozilla/5.0 (Linux; Android 13) ProkipRecorder/1.0")]


def call(path, data=None, ajax=False, tries=4):
    """Return (final_url, body). data=None means GET. Prokip is slow, so retry."""
    url = path if path.startswith("http") else BASE + path
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, data=body)
            if ajax:
                req.add_header("X-Requested-With", "XMLHttpRequest")
            with opener.open(req, timeout=180) as r:
                return r.geturl(), r.read().decode("utf-8", "replace")
        except (urllib.error.URLError, OSError) as e:
            last = e
            time.sleep(4)
    sys.exit(f"Prokip did not answer after {tries} tries: {last}")


def login():
    user = os.environ.get("PROKIP_USER")
    pwd = os.environ.get("PROKIP_PASS")
    if not (user and pwd):
        path = os.path.join(HERE, ".prokip-login")
        if os.path.exists(path):
            lines = [l.strip() for l in open(path) if l.strip()]
            user, pwd = lines[0], lines[1]
    if not (user and pwd):
        user = input("Prokip username: ").strip()
        pwd = getpass.getpass("Prokip password: ")
    page = call("/login")[1]
    token = re.search(r'name="_token"[^>]*value="([^"]+)"', page).group(1)
    final, _ = call("/login", {"_token": token, "username": user, "password": pwd})
    if "/login" in final:
        sys.exit("Login failed. Check the username and password.")
    return user


def loc_id(name):
    key = (name or "").strip().lower()
    for k, v in STORES.items():
        if key in (k, STORE_NAMES[v].lower()):
            return v
    sys.exit(f"Unknown store {name!r}. Use one of: tanke, unilorin, extra, special.")


def search(term, loc, limit=25):
    q = urllib.parse.urlencode({"location_id": loc, "term": term, "not_for_selling": 0, "is_service": 0})
    try:
        return json.loads(call(f"/products/list?{q}", ajax=True)[1])[:limit]
    except ValueError:
        return []


def show(rows):
    for r in rows:
        print(f"  {r['name']:<42} sku={r.get('sub_sku','')} stock={float(r.get('qty_available') or 0):.0f} "
              f"price={r.get('selling_price','')} var={r.get('variation_id')}")


def product_row(variation_id, loc):
    """product_id, product_unit_id and stock check, from the POS row endpoint."""
    body = call(f"/sells/pos/get_product_row/{variation_id}/{loc}", ajax=True)[1]
    try:
        data = json.loads(body)
    except ValueError:
        sys.exit(f"Bad reply for variation {variation_id}: {body[:120]}")
    if not data.get("success", True) and "html_content" not in data:
        sys.exit(f"Prokip refused variation {variation_id} in {STORE_NAMES[loc]}: {data.get('msg')}")
    html = data["html_content"]

    def field(name):
        m = re.search(r'name="products\[1\]\[' + name + r'\]"[^>]*value="([^"]*)"', html)
        return m.group(1) if m else ""

    return field("product_id"), field("product_unit_id")


def money(v):
    return float(str(v).replace(",", "").replace("₦", "").strip())


def resolve(line, loc):
    """Find the Prokip product for one line. Returns (variation_id, product_id, unit_id, name)."""
    vid = line.get("variation_id")
    name = line.get("item", "")
    if not vid:
        rows = search(name, loc)
        if not rows:
            sys.exit(f"No product matches {name!r} at {STORE_NAMES[loc]}. Try: find \"{name}\"")
        if len(rows) > 1:
            exact = [r for r in rows if r["name"].strip().lower() == name.strip().lower()]
            rows = exact or rows
        if len(rows) > 1:
            print(f"\n{len(rows)} products match {name!r} at {STORE_NAMES[loc]}:")
            show(rows)
            sys.exit("Add \"variation_id\" to this line in the spec and run again.")
        vid = rows[0]["variation_id"]
        name = rows[0]["name"]
    pid, unit = product_row(vid, loc)
    return vid, pid, unit, name


def create(loc, date, lines, note, method, contact):
    page = call("/sells/create")[1]
    token = re.search(r'name="_token"[^>]*value="([^"]+)"', page).group(1)
    sub = re.search(r'name="_submission_token"[^>]*value="([^"]+)"', page)
    data = {
        "_token": token, "_submission_token": sub.group(1) if sub else "",
        "location_id": loc, "select_location_id": loc, "contact_id": contact,
        "transaction_date": date, "due_date": date.split()[0],
        "status": "final", "is_direct_sale": "0", "invoice_prefix": "",
        "discount_type": "percentage", "discount_amount": "0.00",
        "tax_calculation_amount": "0.00", "tax_rate_id": "", "sell_price_tax": "includes",
        "sale_note": note, "shipping_charges": "0",
        "is_save_and_print": "0", "is_save_as_draft": "0", "is_save_and_send": "0",
        "is_save_and_record_payment": "1",
    }
    total = 0.0
    for i, ln in enumerate(lines):
        price = money(ln["price"])
        qty = float(ln["qty"])
        total += price * qty
        data.update({
            f"products[{i}][product_id]": str(ln["product_id"]),
            f"products[{i}][variation_id]": str(ln["variation_id"]),
            f"products[{i}][quantity]": str(qty),
            f"products[{i}][unit_price]": f"{price:.2f}",
            f"products[{i}][unit_price_inc_tax]": f"{price:.2f}",
            f"products[{i}][product_type]": "single",
            f"products[{i}][enable_stock]": "1",
            f"products[{i}][product_unit_id]": str(ln["unit_id"]),
            f"products[{i}][base_unit_multiplier]": "1",
            f"products[{i}][item_tax]": "0.00",
            f"products[{i}][line_discount_type]": "fixed",
            f"products[{i}][line_discount_amount]": "0.00",
            f"products[{i}][sell_line_note]": ln.get("line_note", ""),
        })
    data["final_total"] = f"{total:.2f}"
    data.update({
        "payment[0][amount]": f"{total:.2f}", "payment[0][method]": method,
        "payment[0][note]": note, "payment[0][paid_on]": date,
        "payment[0][account_id]": "",
    })
    final, _ = call("/pos", data)
    if "/sells/create" in final:
        sys.exit("Prokip did not save the invoice. Check the lines, prices and stock.")
    return total


def list_day(day, loc=None):
    q = urllib.parse.urlencode({"draw": 1, "start": 0, "length": 50, "is_invoice": 1,
                                "start_date": day, "end_date": day,
                                **({"location_id": loc} if loc else {})})
    data = json.loads(call(f"/sells?{q}", ajax=True)[1])
    found = []
    for r in data.get("data", []):
        total = re.search(r'data-orig-value="([\d.]+)"', r.get("final_total", ""))
        found.append((r.get("invoice_no"), r.get("transaction_date"), htmllib.unescape(r.get("business_location") or ""),
                      float(total.group(1)) if total else 0.0, r["DT_RowAttr"]["data-href"]))
    return found


def parse_invoice_fields(page):
    """Read the sell edit form fields (name -> value) from the page HTML."""
    m = re.search(r'<form\b[^>]*id="edit_sell_form".*?</form>', page, re.S)
    if not m:
        sys.exit("Could not find the invoice edit form.")
    form = m.group(0)
    fields = {}
    for t in re.finditer(r'<(input|select|textarea)\b[^>]*>', form, re.S):
        tag = t.group(0)
        kind = t.group(1)
        nm = re.search(r'name="([^"]+)"', tag)
        if not nm:
            continue
        name = nm.group(1)
        if kind == "select":
            end = form.find("</select>", t.end())
            inner = form[t.end():end]
            sel = None
            for o in re.finditer(r'<option\b[^>]*>', inner):
                if "selected" in o.group(0):
                    v = re.search(r'value="([^"]*)"', o.group(0))
                    sel = v.group(1) if v else ""
            fields[name] = sel if sel is not None else ""
        elif kind == "textarea":
            end = form.find("</textarea>", t.end())
            fields[name] = form[t.end():end]
        else:
            typ = re.search(r'type="([^"]*)"', tag)
            if typ and typ.group(1) in ("checkbox", "radio") and "checked" not in tag:
                continue
            vm = re.search(r'value="([^"]*)"', tag)
            fields[name] = vm.group(1) if vm else ""
    return fields


def invoice_line_indexes(fields):
    return sorted({int(m.group(1)) for k in fields
                   for m in [re.match(r"products\[(\d+)\]", k)] if m})


def invoice_total(fields, indexes):
    return sum(money(fields[f"products[{i}][unit_price]"]) * float(fields[f"products[{i}][quantity]"])
               for i in indexes)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    cmd = sys.argv[1]
    args = [a for a in sys.argv[2:] if not a.startswith("--")]
    flags = [a for a in sys.argv[2:] if a.startswith("--")]
    store = None
    if "--store" in sys.argv:
        store = sys.argv[sys.argv.index("--store") + 1]
        args = [a for a in args if a != store]
    login()

    if cmd == "find":
        locs = [loc_id(store)] if store else [STORES["tanke"], STORES["extra"], STORES["unilorin"], STORES["special"]]
        for term in args:
            print(f"### {term}")
            for loc in locs:
                rows = search(term, loc)
                print(f"== {STORE_NAMES[loc]}")
                show(rows)
        return

    if cmd == "list":
        for inv, when, where, total, url in list_day(args[0], loc_id(store) if store else None):
            print(f"{inv:<10} {when:<18} {where:<28} {total:>10,.2f}  {url}")
        return

    if cmd == "post":
        for spec_path in args:
            spec = json.load(open(spec_path))
            top_loc = loc_id(spec.get("store"))
            date = spec.get("date") or __import__("time").strftime("%m/%d/%Y %H:%M")
            method = spec.get("payment", "other")
            contact = str(spec.get("contact_id", WALK_IN_CONTACT))
            note = spec.get("note", "")
            groups = {}
            for ln in spec["lines"]:
                loc = loc_id(ln.get("store")) if ln.get("store") else top_loc
                vid, pid, unit, name = resolve(ln, loc)
                groups.setdefault(loc, []).append({**ln, "variation_id": vid, "product_id": pid,
                                                   "unit_id": unit, "name": name})
            print(f"\n{spec.get('store','?')} — {date} — {method}")
            for loc, lines in groups.items():
                total = sum(money(l["price"]) * float(l["qty"]) for l in lines)
                print(f"\n{STORE_NAMES[loc]} invoice, {len(lines)} line(s), total {total:,.2f}")
                for l in lines:
                    print(f"  {l['qty']:>4} x {money(l['price']):>9,.2f}  {l['name']} (var {l['variation_id']})")
            if "--yes" not in flags:
                print("\nNot posted. Run again with --yes to post.")
                continue
            for loc, lines in groups.items():
                total = create(loc, date, lines, note, method, contact)
                print(f"\nPosted {STORE_NAMES[loc]} invoice, total {total:,.2f}.")
                day = "/".join([date.split()[0].split("/")[2], date.split()[0].split("/")[0],
                                date.split()[0].split("/")[1]])
                for inv, when, where, t, url in list_day(day, loc)[:3]:
                    print(f"  {inv}  {when}  {t:,.2f}  {url}")
        return

    if cmd == "edit":
        for spec_path in args:
            spec = json.load(open(spec_path))
            sid = str(spec.get("sell_id") or "").strip()
            if not sid:
                sys.exit(f"{spec_path}: add sell_id (the number in the /sells/<id> link).")
            _, page = call(f"/sells/{sid}/edit")
            fields = parse_invoice_fields(page)
            loc = fields.get("location_id") or ""
            if not loc:
                sys.exit(f"Invoice {sid}: no location_id in the edit form.")
            idxs = invoice_line_indexes(fields)
            cur_total = invoice_total(fields, idxs)
            new_lines = []
            for ln in spec.get("lines", []):
                vid, pid, unit, name = resolve(ln, loc)
                new_lines.append({**ln, "variation_id": vid, "product_id": pid,
                                  "unit_id": unit, "name": name})
            print(f"\nInvoice {fields.get('invoice_no', '?')} — "
                  f"{STORE_NAMES.get(loc, loc)}: {len(idxs)} line(s), total {cur_total:,.2f}")
            for ln in new_lines:
                print(f"  add {float(ln['qty']):>4} x {money(ln['price']):>9,.2f}  "
                      f"{ln['name']} (var {ln['variation_id']})")
            start = (max(idxs) + 1) if idxs else 0
            for off, ln in enumerate(new_lines):
                i = start + off
                price = money(ln["price"])
                qty = float(ln["qty"])
                line = {
                    "product_id": ln["product_id"], "variation_id": ln["variation_id"],
                    "quantity": f"{qty:.2f}", "unit_price": f"{price:.2f}",
                    "unit_price_inc_tax": f"{price:.2f}", "product_type": "single",
                    "enable_stock": "1", "product_unit_id": ln["unit_id"],
                    "base_unit_multiplier": "1", "item_tax": "0.00",
                    "line_discount_type": "fixed", "line_discount_amount": "0.00",
                    "sell_line_note": ln.get("line_note", ""), "tax_id": "",
                    "previous_quantity": "0.0000", "last_purchased_price": "",
                }
                for key, value in line.items():
                    fields[f"products[{i}][{key}]"] = value
            new_total = cur_total + sum(money(l["price"]) * float(l["qty"]) for l in new_lines)
            fields["final_total"] = f"{new_total:.2f}"
            fields["payment[0][amount]"] = f"{new_total:.2f}"
            fields["status"] = "final"
            fields["contact_id"] = str(WALK_IN_CONTACT)
            fields["is_save_and_record_payment"] = "1"
            if spec.get("note"):
                fields["sale_note"] = spec["note"]
                fields["payment[0][note]"] = spec["note"]
            print(f"  new total {new_total:,.2f}")
            if "--yes" not in flags:
                print("Not saved. Run again with --yes to save.")
                continue
            final, _ = call(f"/pos/{sid}", fields)
            print(f"Saved invoice {sid}: {final}")
            _, page2 = call(f"/sells/{sid}/edit")
            fields2 = parse_invoice_fields(page2)
            idxs2 = invoice_line_indexes(fields2)
            print(f"  verified {len(idxs2)} line(s), total {invoice_total(fields2, idxs2):,.2f}")
        return

    print(__doc__)


if __name__ == "__main__":
    main()
