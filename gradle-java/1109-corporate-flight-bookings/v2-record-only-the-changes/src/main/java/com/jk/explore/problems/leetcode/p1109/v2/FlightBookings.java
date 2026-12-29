package com.jk.explore.problems.leetcode.p1109.v2;

import java.util.*;

public class FlightBookings {

    public int[] corpFlightBookings(int[][] bookings, int n) {
        int[] seats = new int[n];
        for (int[] b : bookings) {
            seats[b[0] - 1] += b[2];
            if (b[1] < n) seats[b[1]] -= b[2];
        }
        for (int i = 1; i < n; i++) seats[i] += seats[i - 1];
        return seats;
    }
}
