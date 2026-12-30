package com.jk.explore.problems.leetcode.p0234.v1;

import java.util.ArrayList;
import java.util.List;

public class PalindromeLinkedList {

    public boolean isPalindrome(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode node = head; node != null; node = node.next) values.add(node.val);
        for (int i = 0, j = values.size() - 1; i < j; i++, j--)
            if (!values.get(i).equals(values.get(j))) return false;
        return true;
    }
}
