package com.jk.explore.problems.leetcode.p1431.v1;

import java.util.ArrayList;
import java.util.List;

public class KidsWithCandies {

    public List<Boolean> kidsWithCandies(int[] candies, int extraCandies) {
        List<Boolean> out = new ArrayList<>();
        for (int own : candies) {
            boolean greatest = true;
            for (int other : candies) if (other > own + extraCandies) greatest = false;
            out.add(greatest);
        }
        return out;
    }
}
