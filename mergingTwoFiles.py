with open("merge1.txt",'r') as f1 , open("merge2.txt",'r') as f2:
    text = f1.read() + '\n' + f2.read()
with open("mergedText.txt",'w') as f:
    f.write(text)