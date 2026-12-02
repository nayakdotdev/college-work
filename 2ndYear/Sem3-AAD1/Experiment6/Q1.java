// Given a list of positive integers (Priority of a list of jobs), write a program to
// say whether the list is a MIN-Priority Queue or not.
// Input: 1,3,2,7,4,6,5,8 Output: YES
// Input: 1,3,4,7,2,5,6,8 Output: NO

class Q1{
    boolean checkMinHeap(int arr[]){
        int n=arr.length;
        for(int i=0;i<n/2;i++){
            int l=2*i+1;
            int r=2*i+2;

            if(l<n&&arr[i]>arr[l])
                return false;

            if(r<n&&arr[i]>arr[r])
                return false;
        }
        return true;
    }
    void main(){
        Q1 ob=new Q1();
        int a[]={1,3,2,7,4,6,5,8};
        int b[]={1,3,4,7,2,5,6,8};
        System.out.println(ob.checkMinHeap(a)?"YES":"NO");
        System.out.println(ob.checkMinHeap(b)?"YES":"NO");
    }
}