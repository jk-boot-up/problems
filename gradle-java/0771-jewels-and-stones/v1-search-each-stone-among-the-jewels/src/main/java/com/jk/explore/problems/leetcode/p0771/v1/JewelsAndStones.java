package com.jk.explore.problems.leetcode.p0771.v1;

import java.util.*;

public class JewelsAndStones {

    public int numJewelsInStones(String jewels, String stones) {
        int count = 0;
        for (char stone : stones.toCharArray()) if (jewels.indexOf(stone) >= 0) count++;
        return count;
    }
}
