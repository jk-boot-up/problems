package com.jk.explore.problems.leetcode.p0973.v3;

import java.util.Arrays;
import java.util.Random;

public class KClosestPoints {

    public int[][] kClosest(int[][] points, int k) {
        int left = 0, right = points.length - 1;
        Random random = new Random(1);
        while (left < right) {
            swap(points, left + random.nextInt(right - left + 1), right);
            int pivot = distance(points[right]), next = left;
            for (int i = left; i < right; i++) if (distance(points[i]) < pivot) swap(points, i, next++);
            swap(points, next, right);
            if (next == k) break;
            if (next < k) left = next + 1;
            else right = next - 1;
        }
        return Arrays.copyOf(points, k);
    }

    private int distance(int[] p) {
        return p[0] * p[0] + p[1] * p[1];
    }

    private void swap(int[][] a, int i, int j) {
        int[] t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
