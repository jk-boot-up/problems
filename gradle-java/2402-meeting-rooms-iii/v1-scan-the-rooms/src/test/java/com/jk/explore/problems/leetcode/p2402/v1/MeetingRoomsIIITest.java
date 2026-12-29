package com.jk.explore.problems.leetcode.p2402.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MeetingRoomsIIITest {

    private final MeetingRoomsIII solution = new MeetingRoomsIII();

    @Test
    void examples() {
        assertEquals(0, solution.mostBooked(2, new int[][]{{0, 10}, {1, 5}, {2, 7}, {3, 4}}));
        assertEquals(1, solution.mostBooked(3, new int[][]{{1, 20}, {2, 10}, {3, 5}, {4, 9}, {6, 8}}));
        assertEquals(0, solution.mostBooked(4, new int[][]{{18, 19}, {3, 12}, {17, 19}, {2, 13}, {7, 10}}));
        assertEquals(0, solution.mostBooked(1, new int[][]{{5, 6}}));
    }
}
