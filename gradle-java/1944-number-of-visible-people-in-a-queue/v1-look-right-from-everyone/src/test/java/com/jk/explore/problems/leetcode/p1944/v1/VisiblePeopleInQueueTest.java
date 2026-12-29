package com.jk.explore.problems.leetcode.p1944.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class VisiblePeopleInQueueTest {

    private final VisiblePeopleInQueue solution = new VisiblePeopleInQueue();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 1, 2, 1, 1, 0}, solution.canSeePersonsCount(new int[]{10, 6, 8, 5, 11, 9}));
        assertArrayEquals(new int[]{4, 1, 1, 1, 0}, solution.canSeePersonsCount(new int[]{5, 1, 2, 3, 10}));
        assertArrayEquals(new int[]{0}, solution.canSeePersonsCount(new int[]{4}));
        assertArrayEquals(new int[]{1, 1, 0}, solution.canSeePersonsCount(new int[]{3, 2, 1}));
    }
}
