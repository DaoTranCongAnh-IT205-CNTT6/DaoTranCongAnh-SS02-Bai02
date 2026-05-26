# Phân tích lỗi: toán tử đang sử dụng trong logic là sai, phải là and chứ ko phải or 
# and có nghĩa là điều kiện a và điều kiện b phải đúng còn or có nghĩa là chỉ cần một trong hai điều kiện đúng là dc
# Sửa lỗi: 

print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age : "))
donor_weight = int(input("Enter donor's weight (kg) : "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")