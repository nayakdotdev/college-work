// Create a singly linked list considering n numbers in a given list one by one.
// For all the nodes after the first node of linked list, if new node is less or equal
// to the first node of list make the new node as first node. But if new node is
// more than the first node then make the new node as the last node. Display the
// linked list after considering all the integers in the list.

class Q1{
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
    void display(){
        Node temp=head;
        while(temp!=null){
            System.out.print(temp.data+" ");
            temp=temp.next;
        }
    }
    void main(){
        Q1 ob=new Q1();
        int a[]={5,3,7,2,8,4};
        for(int x:a)
            ob.insert(x);
        ob.display();
    }
}