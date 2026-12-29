package com.jk.explore.problems.leetcode.p2074.v2;

import java.util.*;

public class ReverseEvenLengthGroups {

    public ListNode reverseEvenLengthGroups(ListNode head) {
        ListNode end = head; // last node of the finished part
        for (int size = 2; end.next != null; size++) {
            int count = 0;
            ListNode last = end;
            while (count < size && last.next != null) {
                last = last.next;
                count++;
            }
            if (count % 2 == 0) {
                ListNode first = end.next;
                for (int k = 1; k < count; k++) { // move the node after first to the front
                    ListNode moved = first.next;
                    first.next = moved.next;
                    moved.next = end.next;
                    end.next = moved;
                }
                last = first;
            }
            end = last;
        }
        return head;
    }
}
