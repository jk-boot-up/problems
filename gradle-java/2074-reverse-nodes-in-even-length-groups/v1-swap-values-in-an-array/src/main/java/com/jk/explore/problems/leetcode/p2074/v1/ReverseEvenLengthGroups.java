package com.jk.explore.problems.leetcode.p2074.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class ReverseEvenLengthGroups {

    public ListNode reverseEvenLengthGroups(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode n = head; n != null; n = n.next) values.add(n.val);
        for (int from = 0, size = 1; from < values.size(); from += size++) {
            int to = Math.min(from + size, values.size());
            if ((to - from) % 2 == 0) Collections.reverse(values.subList(from, to));
        }
        int i = 0;
        for (ListNode n = head; n != null; n = n.next) n.val = values.get(i++);
        return head;
    }
}
