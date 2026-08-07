#b1
def validate_registration_input(name, email, phone):

    name = name.strip()
    email = email.strip().lower()
    phone = phone.strip()

    error = ""

    if "@" not in email:
        error = "Thiếu '@'"

    elif (
        len(phone) != 10
        or not phone.isdigit()
        or phone[:2] not in ["03", "05", "07", "08", "09"]
    ):
        error = "Sai đầu số VN"

    if error:
        return name, email, phone, False, error

    return name, email, phone, True, error



#b2
def safe_process_invoice(order_id, raw_total, discount_code, is_vip):

    try:
        total = float(raw_total)

        discount = 0

        if discount_code == "VIP10":
            discount = total * 0.1

        elif discount_code == "VIP20":
            discount = total * 0.2

        after_discount = total - discount

        vat = after_discount * 0.1

        final_total = after_discount + vat

        print(
            f"[{order_id}] Tổng: {final_total:,.0f} VNĐ"
        )

    except ValueError:
        print(
            f"Xử lý lỗi [{order_id}]: "
            f"Số tiền '{raw_total}' không hợp lệ!"
        )