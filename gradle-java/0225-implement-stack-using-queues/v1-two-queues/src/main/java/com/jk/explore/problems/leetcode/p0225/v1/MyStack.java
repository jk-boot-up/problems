package com.jk.explore.problems.leetcode.p0225.v1;

import java.util.ArrayDeque;
import java.util.Queue;

public class MyStack {

    private Queue<Integer> queue = new ArrayDeque<>(), helper = new ArrayDeque<>();
    private int top;

    public void push(int x) {
        queue.add(x);
        top = x;
    }

    public int pop() {
        while (queue.size() > 1) {
            top = queue.remove();
            helper.add(top);
        }
        int last = queue.remove();
        Queue<Integer> t = queue;
        queue = helper;
        helper = t;
        return last;
    }

    public int top() {
        return top;
    }

    public boolean empty() {
        return queue.isEmpty();
    }
}
