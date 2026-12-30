package com.jk.explore.problems.leetcode.p1603.v1;

import java.util.ArrayList;
import java.util.List;

public class ParkingSystem {

    private final int[] capacity;
    private final List<Integer> parked = new ArrayList<>();

    public ParkingSystem(int big, int medium, int small) {
        capacity = new int[]{0, big, medium, small};
    }

    public boolean addCar(int carType) {
        int same = 0;
        for (int car : parked) if (car == carType) same++;
        if (same == capacity[carType]) return false;
        parked.add(carType);
        return true;
    }
}
