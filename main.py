from Octagon import octagon

def main():
    storona_oct=octagon(float(input('введите длину стороны октагона: ')))
    storona_oct.opis()
    storona_oct.vpis()
    storona_oct.perim() 
    storona_oct.square()
    storona_oct.draw_oct()
    
if __name__ == '__main__':
    main()
