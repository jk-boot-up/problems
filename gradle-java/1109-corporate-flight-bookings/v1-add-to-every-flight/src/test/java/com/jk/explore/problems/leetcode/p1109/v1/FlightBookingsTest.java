package com.jk.explore.problems.leetcode.p1109.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FlightBookingsTest {

    private final FlightBookings solution = new FlightBookings();

    @Test
    void examples() {
        assertArrayEquals(new int[]{10, 55, 45, 25, 25}, solution.corpFlightBookings(new int[][]{{1, 2, 10}, {2, 3, 20}, {2, 5, 25}}, 5));
        assertArrayEquals(new int[]{10, 25}, solution.corpFlightBookings(new int[][]{{1, 2, 10}, {2, 2, 15}}, 2));
        assertArrayEquals(new int[]{0, 7, 0}, solution.corpFlightBookings(new int[][]{{2, 2, 7}}, 3));
    }
}
