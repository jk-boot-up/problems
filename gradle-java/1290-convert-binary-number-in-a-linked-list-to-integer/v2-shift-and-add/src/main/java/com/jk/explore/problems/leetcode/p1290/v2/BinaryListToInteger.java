package com.jk.explore.problems.leetcode.p1290.v2;

import java.util.*;

public class BinaryListToInteger {

    public int getDecimalValue(ListNode head) {
        int value = 0;
        for (ListNode n = head; n != null; n = n.next) value = value << 1 | n.val;
        return value;
    }
}
