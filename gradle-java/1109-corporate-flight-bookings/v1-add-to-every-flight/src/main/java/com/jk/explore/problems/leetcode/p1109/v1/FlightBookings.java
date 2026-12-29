package com.jk.explore.problems.leetcode.p1109.v1;

import java.util.*;

public class FlightBookings {

    public int[] corpFlightBookings(int[][] bookings, int n) {
        int[] seats = new int[n];
        for (int[] b : bookings)
            for (int f = b[0] - 1; f < b[1]; f++) seats[f] += b[2];
        return seats;
    }
}
