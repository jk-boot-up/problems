package com.jk.explore.problems.leetcode.p1396.v1;

import java.util.ArrayList;
import java.util.List;

public class UndergroundSystem {

    private static class Trip {
        int id, begin, end = -1;
        String from, to;
    }

    private final List<Trip> trips = new ArrayList<>();

    public void checkIn(int id, String stationName, int t) {
        Trip trip = new Trip();
        trip.id = id;
        trip.from = stationName;
        trip.begin = t;
        trips.add(trip);
    }

    public void checkOut(int id, String stationName, int t) {
        int i = trips.size() - 1;
        while (trips.get(i).id != id) i--;
        trips.get(i).to = stationName;
        trips.get(i).end = t;
    }

    public double getAverageTime(String startStation, String endStation) {
        long total = 0, count = 0;
        for (Trip trip : trips) {
            if (trip.end < 0 || !trip.from.equals(startStation) || !trip.to.equals(endStation)) continue;
            total += trip.end - trip.begin;
            count++;
        }
        return (double) total / count;
    }
}
