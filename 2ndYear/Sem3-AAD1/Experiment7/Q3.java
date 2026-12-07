// Reverse the contents of a Doubly Linked List without using recursion.

class Q3{
    class Node{
        int data;
        Node prev,next;
        Node(int d){
            data=d;
            prev=next=null;
        }
    }
    Node head=null;
    void insert(int x){
        Node nn=new Node(x);
        if(head==null){
            head=nn;
            return;
        }
        Node temp=head;
        while(temp.next!=null)
            temp=temp.next;
        temp.next=nn;
        nn.prev=temp;
    }
    void reverse(){
        Node temp=head;
        Node t=null;
        while(temp!=null){
            t=temp.prev;
            temp.prev=temp.next;
            temp.next=t;
            head=temp;
            temp=temp.prev;
        }
    }
    void display(){
        Node temp=head;
        while(temp!=null){
            System.out.print(temp.data+" ");
            temp=temp.next;
        }
    }
    void main(){
        Q3 ob=new Q3();
        int a[]={1,2,3,4,5};
        for(int x:a)
            ob.insert(x);
        ob.reverse();
        ob.display();
    }
}