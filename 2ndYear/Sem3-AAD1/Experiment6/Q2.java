// Given a list of keys {8, 5, 7, 4, 1, 6, 3, 2}, for a MAX-Priority Queue. Write
// an algorithm and subsequently a program to increase the key of a specific
// element in the MAX-Priority Queue.

class Q2{
    void increaseKey(int arr[],int i,int key){
        if(key<arr[i]){
            System.out.println("New key is smaller");
            return;
        }
        arr[i]=key;
        while(i>0&&arr[(i-1)/2]<arr[i]){
            int p=(i-1)/2;
            int temp=arr[i];
            arr[i]=arr[p];
            arr[p]=temp;
            i=p;
        }
    }
    void main(){
        Q2 ob=new Q2();
        int a[]={8,5,7,4,1,6,3,2};
        ob.increaseKey(a,4,10);
        for(int x:a)
            System.out.print(x+" ");
    }
}