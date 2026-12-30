package com.jk.explore.problems.leetcode.p1552.v1;

import java.util.Arrays;

public class MagneticForce {

    public int maxDistance(int[] position, int m) {
        Arrays.sort(position);
        for (int d = (position[position.length - 1] - position[0]) / (m - 1); ; d--) {
            int placed = 1, last = position[0];
            for (int p : position) {
                if (p - last >= d) {
                    placed++;
                    last = p;
                }
            }
            if (placed >= m) return d;
        }
    }
}
