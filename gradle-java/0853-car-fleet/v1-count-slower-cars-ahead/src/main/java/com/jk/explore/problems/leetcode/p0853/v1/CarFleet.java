package com.jk.explore.problems.leetcode.p0853.v1;

import java.util.*;

public class CarFleet {

    public int carFleet(int target, int[] position, int[] speed) {
        int fleets = 0;
        for (int i = 0; i < position.length; i++) {
            boolean leads = true;
            for (int j = 0; j < position.length && leads; j++) {
                boolean ahead = position[j] > position[i];
                boolean slower = (long) (target - position[j]) * speed[i] >= (long) (target - position[i]) * speed[j];
                if (ahead && slower) leads = false;
            }
            if (leads) fleets++;
        }
        return fleets;
    }
}
