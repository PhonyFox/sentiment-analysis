import json

OUTPUT_FILE_WITH_USERNAME = "messages_with_username.txt"
OUTPUT_FILE_NO_USERNAME = "messages_no_username.txt"


def append_json_line(obj, filename):
    """
    اضافه کردن یک شیء JSON به فایل (هر خط یک JSON).
    """
    with open(filename, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False))
        f.write("\n")


def process_messages_from_file(input_file):
    """
    خواندن داده‌ها از فایل و ذخیره کردن پیام‌هایی که نام کاربری دارند یا ندارند.
    """
    with open(input_file, "r", encoding="utf-8") as file:
        for line in file:
            try:
                data = json.loads(line.strip())  # تبدیل هر خط به دیکشنری
                text = data.get("text", "")  # گرفتن متن پیام

                # بررسی وجود "نام کاربری : موجود نیست!" در متن
                if "نام کاربری : موجود نیست!" in text:
                    append_json_line(data, OUTPUT_FILE_NO_USERNAME)  # پیام‌هایی که نام کاربری ندارند
                elif "نام کاربری :" in text:  # در صورتی که نام کاربری موجود باشد
                    append_json_line(data, OUTPUT_FILE_WITH_USERNAME)  # پیام‌هایی که نام کاربری دارند

            except json.JSONDecodeError as e:
                print(f"Error decoding JSON: {e}")
            except Exception as e:
                print(f"Error processing message: {e}")


def main():
    input_file = "uni-a-m-analys/bot_messages.txt"  # فایل حاوی پیام‌های ذخیره‌شده
    process_messages_from_file(input_file)
    print("Messages processed and saved into separate files.")


if __name__ == "__main__":
    main()
