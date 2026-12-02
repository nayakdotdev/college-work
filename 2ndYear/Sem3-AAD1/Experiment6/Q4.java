// Given an array of positive integers, write a program to sort it in descending
// order using the HEAP-SORT algorithm.

class Q4{
    void heapify(int arr[],int n,int i){
        int smallest=i;
        int l=2*i+1;
        int r=2*i+2;
        if(l<n&&arr[l]<arr[smallest])
            smallest=l;
        if(r<n&&arr[r]<arr[smallest])
            smallest=r;
        if(smallest!=i){
            int temp=arr[i];
            arr[i]=arr[smallest];
            arr[smallest]=temp;
            heapify(arr,n,smallest);
        }
    }
    void heapSort(int arr[]){
        int n=arr.length;
        for(int i=n/2-1;i>=0;i--)
            heapify(arr,n,i);
        for(int i=n-1;i>0;i--){
            int temp=arr[0];
            arr[0]=arr[i];
            arr[i]=temp;
            heapify(arr,i,0);
        }
        for(int x:arr)
            System.out.print(x+" ");
    }
    void main(){
        Q4 ob=new Q4();
        int a[]={8,5,7,4,1,6,3,2};
        ob.heapSort(a);
    }
}