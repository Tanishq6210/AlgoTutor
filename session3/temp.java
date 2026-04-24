class temp {
    int a;
    static int b = 2;
    static final int c = 5;
    temp(int a) {
        this.a = a;
    }

    public static void main(String[] args) {
        System.out.println(temp.b);
        temp.b = 10;
        System.out.println(temp.b);
        temp.c = 6;
    }
}

class temp1 extends temp {
    temp1(int a) {
        super(a);
    }
}