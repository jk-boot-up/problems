package com.jk.explore.problems.leetcode.p0605.v1;

import java.util.*;

public class CanPlaceFlowers {

    public boolean canPlaceFlowers(int[] flowerbed, int n) {
        int empty = 1, room = 0;
        for (int place : flowerbed) {
            if (place == 0) {
                empty++;
            } else {
                room += (empty - 1) / 2;
                empty = 0;
            }
        }
        room += empty / 2;
        return room >= n;
    }
}
