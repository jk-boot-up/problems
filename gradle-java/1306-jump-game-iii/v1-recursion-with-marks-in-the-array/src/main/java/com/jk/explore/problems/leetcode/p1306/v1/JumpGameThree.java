package com.jk.explore.problems.leetcode.p1306.v1;

import java.util.*;

public class JumpGameThree {

    public boolean canReach(int[] arr, int start) {
        if (start < 0 || start >= arr.length || arr[start] < 0) return false;
        if (arr[start] == 0) return true;
        int jump = arr[start];
        arr[start] = -jump;
        return canReach(arr, start + jump) || canReach(arr, start - jump);
    }
}
