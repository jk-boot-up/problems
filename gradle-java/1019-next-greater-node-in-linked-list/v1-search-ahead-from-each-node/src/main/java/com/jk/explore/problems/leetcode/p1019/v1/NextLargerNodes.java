package com.jk.explore.problems.leetcode.p1019.v1;

import java.util.*;

public class NextLargerNodes {

    public int[] nextLargerNodes(ListNode head) {
        int n = 0;
        for (ListNode a = head; a != null; a = a.next) n++;
        int[] answer = new int[n];
        int i = 0;
        for (ListNode a = head; a != null; a = a.next, i++) {
            ListNode b = a.next;
            while (b != null && b.val <= a.val) b = b.next;
            if (b != null) answer[i] = b.val;
        }
        return answer;
    }
}
