package com.jk.explore.problems.leetcode.p1095.v1;

import java.util.*;

public class FindInMountainArray {

    interface MountainArray {
        int get(int index);

        int length();
    }

    public int findInMountainArray(int target, MountainArray mountainArr) {
        for (int i = 0; i < mountainArr.length(); i++) if (mountainArr.get(i) == target) return i;
        return -1;
    }
}
