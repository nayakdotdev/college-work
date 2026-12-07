// Write a method to print the Singly Linked List in reverse order for the linked
// list created in Q-1. Hint: Use recursion.

class Q2{
    class Node{
        int data;
        Node next;
        Node(int d){
            data=d;
            next=null;
        }
    }
    Node head=null;
    void insert(int x){
        Node nn=new Node(x);
        if(head==null){
            head=nn;
            return;
        }
        if(x<=head.data){
            nn.next=head;
            head=nn;
        }
        else{
            Node temp=head;

            while(temp.next!=null)
                temp=temp.next;

            temp.next=nn;
        }
    }
    void reversePrint(Node temp){
        if(temp==null)
            return;
        reversePrint(temp.next);
        System.out.print(temp.data+" ");
    }
    void main(){
        Q2 ob=new Q2();
        int a[]={5,3,7,2,8,4};
        for(int x:a)
            ob.insert(x);
        System.out.print("Reverse List: ");
        ob.reversePrint(ob.head);
    }
}