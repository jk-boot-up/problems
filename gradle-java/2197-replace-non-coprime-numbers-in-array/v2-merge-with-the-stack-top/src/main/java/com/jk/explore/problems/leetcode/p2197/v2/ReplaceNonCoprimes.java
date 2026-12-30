package com.jk.explore.problems.leetcode.p2197.v2;

import java.util.ArrayList;
import java.util.List;

public class ReplaceNonCoprimes {

    public List<Integer> replaceNonCoprimes(int[] nums) {
        List<Integer> stack = new ArrayList<>();
        for (int x : nums) {
            while (!stack.isEmpty()) {
                int gcd = gcd(stack.getLast(), x);
                if (gcd == 1) break;
                x = stack.removeLast() / gcd * x;
            }
            stack.add(x);
        }
        return stack;
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
