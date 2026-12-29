package com.jk.explore.problems.leetcode.p0881.v2;

import java.util.*;

public class BoatsToSavePeople {

    public int numRescueBoats(int[] people, int limit) {
        int[] count = new int[limit + 1];
        for (int weight : people) count[weight]++;
        int boats = 0, left = people.length, light = 1, heavy = limit;
        while (left > 0) {
            while (count[heavy] == 0) heavy--;
            count[heavy]--;
            left--;
            boats++;
            while (left > 0 && count[light] == 0) light++;
            if (left > 0 && light + heavy <= limit) {
                count[light]--;
                left--;
            }
        }
        return boats;
    }
}
