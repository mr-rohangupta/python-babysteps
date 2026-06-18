from collections import namedtuple

Vertex = namedtuple('Vertex', ['x','y'])

v = Vertex(10,20)

print('Vertex 1 :',v.x)
print('vertex 2 :', v.y)

print('Vertex 1 with index :', v[0])
print('Vertex 2 with index :', v[1])

print("Accessing using getAttr (p, 'x'):", getattr(v,'x'))
print("Accessing using getAttr (p, 'x'):", getattr(v,'x'))

d = v._asdict()

print(d)