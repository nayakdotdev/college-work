// Write a program to find the kth largest element from a given list of n integers.
// (NOTE:Use the concept of CREATE-HEAP and Delete-Element from Heap.)

class Q3{
    void heapify(int arr[],int n,int i){
        int largest=i;
        int l=2*i+1;
        int r=2*i+2;
        if(l<n&&arr[l]>arr[largest])
            largest=l;
        if(r<n&&arr[r]>arr[largest])
            largest=r;
        if(largest!=i){
            int temp=arr[i];
            arr[i]=arr[largest];
            arr[largest]=temp;
            heapify(arr,n,largest);
        }
    }
    int kthLargest(int arr[],int k){
        int n=arr.length;
        for(int i=n/2-1;i>=0;i--)
            heapify(arr,n,i);
        for(int i=1;i<k;i++){
            arr[0]=arr[n-1];
            n--;
            heapify(arr,n,0);
        }
        return arr[0];
    }
    void main(){
        Q3 ob=new Q3();
        int a[]={8,5,7,4,1,6,3,2};
        int k=3;
        System.out.println("Kth Largest Element: "+ob.kthLargest(a,k));
    }
}