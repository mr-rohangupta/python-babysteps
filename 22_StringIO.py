import io

word1 = "word"

sio = io.StringIO(word1)
sio.seek(3)
sio.write('LD')

print('String after format ',sio.getvalue())
