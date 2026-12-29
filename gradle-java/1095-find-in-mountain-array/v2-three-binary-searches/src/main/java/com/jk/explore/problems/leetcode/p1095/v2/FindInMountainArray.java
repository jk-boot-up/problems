package com.jk.explore.problems.leetcode.p1095.v2;

import java.util.*;

public class FindInMountainArray {

    interface MountainArray {
        int get(int index);

        int length();
    }

    public int findInMountainArray(int target, MountainArray mountainArr) {
        int lo = 0, hi = mountainArr.length() - 1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (mountainArr.get(mid) < mountainArr.get(mid + 1)) lo = mid + 1;
            else hi = mid;
        }
        int peak = lo, left = search(mountainArr, target, 0, peak, 1);
        return left >= 0 ? left : search(mountainArr, target, peak, mountainArr.length() - 1, -1);
    }

    private int search(MountainArray a, int target, int lo, int hi, int sign) {
        while (lo <= hi) {
            int mid = (lo + hi) / 2, compare = sign * Integer.compare(a.get(mid), target);
            if (compare == 0) return mid;
            if (compare < 0) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
}
