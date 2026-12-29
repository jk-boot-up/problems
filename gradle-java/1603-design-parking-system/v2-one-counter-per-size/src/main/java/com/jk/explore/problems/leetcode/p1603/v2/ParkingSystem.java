package com.jk.explore.problems.leetcode.p1603.v2;

import java.util.*;

public class ParkingSystem {

    private final int[] free;

    public ParkingSystem(int big, int medium, int small) {
        free = new int[]{0, big, medium, small};
    }

    public boolean addCar(int carType) {
        if (free[carType] == 0) return false;
        free[carType]--;
        return true;
    }
}
