"""
사칙연산 계산기
덧셈, 뺄셈, 곱셈, 나눗셈을 지원하는 계산기 프로그램
"""

def calculate(operation, num1, num2):
    """
    사칙연산을 수행하는 함수
    
    Args:
        operation: 연산자 ('+', '-', '*', '/')
        num1: 첫 번째 숫자
        num2: 두 번째 숫자
    
    Returns:
        계산 결과
    """
    operations = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else None
    }
    
    if operation not in operations:
        raise ValueError(f"지원하지 않는 연산자입니다: {operation}")
    
    if operation == '/' and num2 == 0:
        raise ValueError("0으로 나눌 수 없습니다!")
    
    return operations[operation](num1, num2)

def get_number(prompt):
    """숫자 입력을 받는 함수"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("올바른 숫자를 입력해주세요.")

def main():
    """메인 함수"""
    print("\n" + "="*50)
    print(" "*15 + "사칙연산 계산기")
    print("="*50)
    
    while True:
        print("\n[사용 가능한 연산]")
        print("  + : 덧셈")
        print("  - : 뺄셈")
        print("  * : 곱셈")
        print("  / : 나눗셈")
        print("  q : 종료")
        print("-"*50)
        
        operation = input("\n연산자를 선택하세요: ").strip()
        
        if operation.lower() == 'q':
            print("\n계산기를 종료합니다. 감사합니다!")
            break
        
        if operation not in ['+', '-', '*', '/']:
            print("잘못된 연산자입니다. 다시 입력해주세요.")
            continue
        
        num1 = get_number("첫 번째 숫자: ")
        num2 = get_number("두 번째 숫자: ")
        
        try:
            result = calculate(operation, num1, num2)
            print(f"\n{'='*50}")
            print(f"  {num1} {operation} {num2} = {result}")
            print(f"{'='*50}")
        except ValueError as e:
            print(f"\n오류: {e}")
        except Exception as e:
            print(f"\n예상치 못한 오류: {e}")

if __name__ == "__main__":
    main()

