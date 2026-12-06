"""
main.py
-------
เมนูหลักของโปรแกรม
  1) ดูข้อมูลธาตุ 1 ตัว  -> เลขอะตอม, เวเลนซ์อิเล็กตรอน, การจัดเรียงอิเล็กตรอนแบบย่อ
  2) เปรียบเทียบธาตุ 2 ตัว -> ไอโซโทป / ไอโซโทน / ไอโซบาร์ (ต้องใส่เลขมวลด้วย)
  3) กด x (หรือ 3) เพื่อออกจากโปรแกรม

ใส่ธาตุได้ทั้งสัญลักษณ์ (Fe) ชื่ออังกฤษ (iron) หรือชื่อไทย (เหล็ก)
"""

import re

from element_module import get_atom_info, compare_nuclides

# รูปแบบ C-12 / C12 / carbon 12 / คาร์บอน-12   และ   12C
PATTERN_NAME_FIRST = re.compile(r"^(.+?)\s*[-_ ]?\s*(\d{1,3})$")
PATTERN_MASS_FIRST = re.compile(r"^(\d{1,3})\s*[-_ ]?\s*(.+)$")


def read_element(prompt):
    """[เมนู 1] วนถามจนกว่าจะกรอกธาตุถูกต้อง (ไม่ต้องใส่เลขมวล)"""
    while True:
        text = input(prompt).strip()
        try:
            return get_atom_info(text)
        except ValueError as error:
            print(f"  ✗ {error}")


def read_nuclide(prompt):
    """[เมนู 2] วนถามจนกว่าจะกรอกธาตุ + เลขมวลถูกต้อง"""
    while True:
        text = input(prompt).strip()

        match = PATTERN_NAME_FIRST.match(text)
        if match:
            name, mass = match.group(1), int(match.group(2))
        else:
            match = PATTERN_MASS_FIRST.match(text)
            if not match:
                print("  ✗ ต้องใส่เลขมวลด้วย ตัวอย่าง: C-12, Fe56, 14N, คาร์บอน-14")
                continue
            mass, name = int(match.group(1)), match.group(2)

        try:
            info = get_atom_info(name)
        except ValueError as error:
            print(f"  ✗ {error}")
            continue

        if mass < info["atomic_number"]:
            print(f"  ✗ เลขมวล ({mass}) ต้องไม่น้อยกว่าเลขอะตอม ({info['atomic_number']})")
            continue

        return info["symbol"], mass, info


def show_atom(info, mass=None, title=None):
    """แสดงข้อมูลธาตุ 1 ตัว (ถ้าใส่ mass จะแสดงเลขมวลและนิวตรอนด้วย)"""
    name = f"{info['symbol']}-{mass}" if mass else info["symbol"]
    print(f"\n=== {title + ': ' if title else ''}{name} ({info['name_en']}) ===")
    print(f"  ชื่อธาตุ (อังกฤษ)            : {info['name_en']}")
    print(f"  เลขอะตอม (Z)                 : {info['atomic_number']}")
    if mass:
        print(f"  เลขมวล (A)                   : {mass}")
        print(f"  จำนวนนิวตรอน (n = A - Z)     : {mass - info['atomic_number']}")
    print(f"  เวเลนซ์อิเล็กตรอน            : {info['valence_electrons']}")
    print(f"  การจัดเรียงอิเล็กตรอนแบบย่อ  : {info['short_config']}")


def show_comparison(sym1, sym2, data):
    """แสดงผลการเปรียบเทียบ"""
    print(f"\n=== ผลการเปรียบเทียบ {sym1}-{data['a1']} กับ {sym2}-{data['a2']} ===")
    print(f"  ผลลัพธ์ : {data['result']}")
    print(f"  เหตุผล  : {data['reason']}")
    print(
        f"  (ไอโซโทป: {'ใช่' if data['isotope'] else 'ไม่ใช่'} | "
        f"ไอโซโทน: {'ใช่' if data['isotone'] else 'ไม่ใช่'} | "
        f"ไอโซบาร์: {'ใช่' if data['isobar'] else 'ไม่ใช่'})"
    )


def function_1():
    """ฟังก์ชันที่ 1: ข้อมูลธาตุ 1 ตัว"""
    info = read_element("กรอกธาตุ (เช่น Fe / iron / เหล็ก): ")
    show_atom(info)


def function_2():
    """ฟังก์ชันที่ 2: เปรียบเทียบธาตุ 2 ตัว"""
    print("กรอกเป็น 'ธาตุ-เลขมวล' เช่น C-12, N-14, O-16")
    sym1, mass1, info1 = read_nuclide("ธาตุที่ 1: ")
    sym2, mass2, info2 = read_nuclide("ธาตุที่ 2: ")

    show_atom(info1, mass1, "ธาตุที่ 1")
    show_atom(info2, mass2, "ธาตุที่ 2")
    show_comparison(sym1, sym2, compare_nuclides(sym1, mass1, sym2, mass2))


def main():
    while True:
        print("\n==============================")
        print(" โปรแกรมข้อมูลธาตุ")
        print("==============================")
        print(" 1) เลขอะตอม / เวเลนซ์อิเล็กตรอน / การจัดเรียงอิเล็กตรอนแบบย่อ")
        print(" 2) เปรียบเทียบไอโซโทป / ไอโซโทน / ไอโซบาร์")
        print(" 3) ออกจากโปรแกรม (กด x)")
        choice = input("เลือกเมนู: ").strip().lower()

        if choice == "1":
            function_1()
        elif choice == "2":
            function_2()
        elif choice in ("x", "3"):
            print("จบการทำงาน")
            break
        else:
            print("  ✗ กรุณาเลือก 1, 2 หรือกด x เพื่อออก")


if __name__ == "__main__":
    main()