raw_input = '   nGuyen vaN aN  ;  2004   '
Choose = 0
while True:
   print('HỆ THÔNG XỬ LÝ THANH VIÊN') 
   print('1. Hiển thị chuỗi dữ liệu gôc')
   print('2. Chuẩn hoa Họ tên và tính Tuổi') 
   print('3. Tạo Mã ID và Email tự động')
   print('4. Thoát chương trình')
   Choose = int(input('Nhập lựa chọn của bạn: '))
   match Choose:
        case 1:
            print(raw_input)
        case 2:
            clean_name = raw_input.strip().title()
            print('Họ và tên: ',clean_name[:12])
            print('Tuổi hiện tại:',2026-2004,'tuổi')
        case 3:
            clean_name = raw_input.strip().title()
            first_name = clean_name[0:6].strip()
            Second_name = clean_name[7:11].strip()
            last_name = clean_name[11:14].strip()
            Id_Year = clean_name[20:25].strip()
            print('Họ và tên:',first_name,Second_name,last_name)
            print('Mã Id: ',last_name+Id_Year)
            print(f'Email: {first_name[0:1].lower() + Second_name[0:1].lower() + last_name.lower()}@gmail.com ')
        case 4:
            break
        case _:
            print('Lỗi cú pháp')
