package com.jk.explore.problems.leetcode.p1290.v1;

import java.util.*;

public class BinaryListToInteger {

    public int getDecimalValue(ListNode head) {
        StringBuilder bits = new StringBuilder();
        for (ListNode n = head; n != null; n = n.next) bits.append(n.val);
        return Integer.parseInt(bits.toString(), 2);
    }
}
