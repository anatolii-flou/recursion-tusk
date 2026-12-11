#include <iostream>
#include <string>
#include <iomanip>
using namespace std;

struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x) : val(x), next(nullptr) {}
};

void printReverse(const string& s, int index = 0) {
    if (index == (int)s.length()) {
        return;
    }
    printReverse(s, index + 1);
    cout << s[index];
}

ListNode* swapPairs(ListNode* head) {
    if (head == nullptr || head->next == nullptr) {
        return head;
    }
    ListNode* first = head;
    ListNode* second = head->next;

    first->next = swapPairs(second->next);
    second->next = first;

    return second;
}

void printList(ListNode* head) {
    if (head == nullptr) {
        cout << "[]" << endl;
        return;
    }
    cout << head->val;
    if (head->next != nullptr) {
        cout << " -> ";
        printList(head->next);
    } else {
        cout << endl;
    }
}

int fib(int n) {
    if (n <= 0) return 0;
    if (n == 1) return 1;
    return fib(n - 1) + fib(n - 2);
}

int climbStairs(int n, int a = 1, int b = 2) {
    if (n == 1) return a;
    if (n == 2) return b;
    return climbStairs(n - 1, b, a + b);
}

double myPow(double x, long long n) {
    if (n == 0) return 1.0;
    if (n < 0) {
        return 1.0 / myPow(x, -n);
    }
    double half = myPow(x, n / 2);
    if (n % 2 == 0) {
        return half * half;
    } else {
        return half * half * x;
    }
}

int main() {
    cout << "1. Reverse 'tiger': ";
    printReverse("tiger");
    cout << endl << endl;

    ListNode* head = new ListNode(1);
    head->next = new ListNode(2);
    head->next->next = new ListNode(3);
    head->next->next->next = new ListNode(4);
    cout << "2. Swap pairs: ";
    head = swapPairs(head);
    printList(head);
    cout << endl;

    cout << "3. Fibonacci F(4): " << fib(4) << endl << endl;

    cout << "4. Climb stairs (n = 3): " << climbStairs(3) << endl << endl;

    cout << fixed << setprecision(5);
    cout << "5. myPow(2.0, 10): " << myPow(2.0, 10) << endl;
    cout << "   myPow(2.1, 3):  " << myPow(2.1, 3) << endl;
    cout << "   myPow(2.0, -2): " << myPow(2.0, -2) << endl;

    return 0;
}
