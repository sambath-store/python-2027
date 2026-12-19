import sys
sys.stdout.reconfigure(encoding='utf-8')
age = 20
has_student_card = True

if age >= 18:
    if has_student_card:
        print("អាចទទួលបានអត្ថប្រយោជន៍និស្សិត")
    else:
        print("សូមបង្ហាញបណ្ណនិស្សិត")
else:
    print("មិនទាន់គ្រប់អាយុ")