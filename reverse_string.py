def reverse_string(s):  # 定义函数：反字符串
  """Return the reversed version of a string."""  # 说明此函数作用
  return s[::-1]  # 把s从后往前取并返回结果

if __name__ == "__main__":  # 仅直接运行此文件时，执行：
  print(reverse_string("abc"))  # 用abc测试打印出cba
