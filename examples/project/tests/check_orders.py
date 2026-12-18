import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.orders import Orders


def retry_same_key():
    store = Orders()
    first = store.submit("acct-a", "key-1")
    second = store.submit("acct-a", "key-1")
    assert first == second, f"expected same order ID, got {first} and {second}"
    assert len(store.orders) == 1, f"expected 1 order, found {len(store.orders)}"


def retry_other_account():
    store = Orders()
    first = store.submit("acct-a", "key-1")
    second = store.submit("acct-b", "key-1")
    assert first != second, "distinct accounts must not share an order ID"
    assert len(store.orders) == 2, f"expected 2 orders, found {len(store.orders)}"


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_orders.py <junit-report-path>")
    suite = ET.Element("testsuite", name="orders")
    failed = False
    for test in (retry_same_key, retry_other_account):
        case = ET.SubElement(suite, "testcase", classname="orders", name=test.__name__)
        try:
            test()
        except AssertionError as exc:
            ET.SubElement(case, "failure").text = str(exc)
            failed = True
    ET.ElementTree(suite).write(sys.argv[1], encoding="utf-8", xml_declaration=True)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
