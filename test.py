from contextlib import contextmanager

@contextmanager
def second():
    try:
        yield 2  # with 블록의 'as num'으로 2를 전달하고 일시 정지
    finally:
        print("종료합니다.")  # with 블록이 끝나면 무조건 실행

def first(num):  # 외부에서 의존성을 주입받도록 파라미터로 선언
    print(num)

if __name__ == "__main__":
    # 호출하는 쪽에서 의존성을 생성해 주입하고 정리까지 책임짐
    with second() as num:
        first(num)