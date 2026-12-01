from feature1 import feature1
from feature2 import feature2
from feature3 import feature3


def main():
    while True:
        print("\n" + "=" * 45)
        print("       서울시 자전거 대여량 예측 서비스")
        print("=" * 45)

        print("1. 자전거 대여량 예측")
        print("2. 두 조건의 대여량 비교")
        print("3. 시간대별 대여량 분석")
        print("0. 프로그램 종료")

        choice = input("\n원하는 기능을 선택하세요: ")

        if choice == "1":
            feature1()

        elif choice == "2":
            feature2()

        elif choice == "3":
            feature3()

        elif choice == "0":
            print("서비스를 종료합니다.")
            break

        else:
            print("잘못된 입력입니다. 다시 선택하세요.")


if __name__ == "__main__":
    main()