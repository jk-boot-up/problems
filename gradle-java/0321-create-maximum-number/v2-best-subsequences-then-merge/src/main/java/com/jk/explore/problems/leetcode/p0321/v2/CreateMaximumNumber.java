package com.jk.explore.problems.leetcode.p0321.v2;

import java.util.*;

public class CreateMaximumNumber {

    public int[] maxNumber(int[] nums1, int[] nums2, int k) {
        int[] best = new int[k];
        for (int i = Math.max(0, k - nums2.length); i <= Math.min(k, nums1.length); i++) {
            int[] c = merge(largest(nums1, i), largest(nums2, k - i));
            if (greater(c, 0, best, 0)) best = c;
        }
        return best;
    }

    /** The largest subsequence of length size. */
    private int[] largest(int[] a, int size) {
        int[] stack = new int[size];
        int top = 0, spare = a.length - size;
        for (int x : a) {
            while (top > 0 && spare > 0 && stack[top - 1] < x) {
                top--;
                spare--;
            }
            if (top < size) stack[top++] = x;
            else spare--;
        }
        return stack;
    }

    private int[] merge(int[] a, int[] b) {
        int[] out = new int[a.length + b.length];
        for (int k = 0, i = 0, j = 0; k < out.length; k++) out[k] = greater(a, i, b, j) ? a[i++] : b[j++];
        return out;
    }

    private boolean greater(int[] a, int i, int[] b, int j) {
        while (i < a.length && j < b.length && a[i] == b[j]) {
            i++;
            j++;
        }
        return j == b.length || i < a.length && a[i] > b[j];
    }
}
