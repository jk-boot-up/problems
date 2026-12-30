package com.jk.explore.problems.leetcode.p2751.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.Deque;
import java.util.List;

public class RobotCollisions {

    public List<Integer> survivedRobotsHealths(int[] positions, int[] healths, String directions) {
        int n = positions.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingInt(i -> positions[i]));
        int[] health = healths.clone();
        Deque<Integer> right = new ArrayDeque<>();
        for (int i : order) {
            if (directions.charAt(i) == 'R') {
                right.push(i);
                continue;
            }
            while (health[i] > 0 && !right.isEmpty()) {
                int j = right.peek(), a = health[i], b = health[j];
                health[i] = a > b ? a - 1 : 0;
                health[j] = b > a ? b - 1 : 0;
                if (health[j] == 0) right.pop();
            }
        }
        List<Integer> out = new ArrayList<>();
        for (int h : health) if (h > 0) out.add(h);
        return out;
    }
}
