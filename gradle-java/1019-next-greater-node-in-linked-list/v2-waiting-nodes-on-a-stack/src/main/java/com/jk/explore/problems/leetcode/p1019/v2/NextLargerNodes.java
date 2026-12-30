package com.jk.explore.problems.leetcode.p1019.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class NextLargerNodes {

    public int[] nextLargerNodes(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode n = head; n != null; n = n.next) values.add(n.val);
        int[] answer = new int[values.size()];
        Deque<Integer> waiting = new ArrayDeque<>();
        for (int i = 0; i < answer.length; i++) {
            while (!waiting.isEmpty() && values.get(waiting.peek()) < values.get(i)) answer[waiting.pop()] = values.get(i);
            waiting.push(i);
        }
        return answer;
    }
}
