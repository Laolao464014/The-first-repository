import sys

def echo():
    # 检查命令行参数中是否包含 "--s"
    shout = "--s" in sys.argv
    message = input("Enter something: ")
    # 如果包含 "--s" 就输出大写，否则正常输出
    print(message.upper() if shout else message)

if __name__ == "__main__":
    echo()