package com.jk.explore.problems.leetcode.p2073.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TicketQueueTest {

    private final TicketQueue solution = new TicketQueue();

    @Test
    void examples() {
        assertEquals(6, solution.timeRequiredToBuy(new int[]{2, 3, 2}, 2));
        assertEquals(8, solution.timeRequiredToBuy(new int[]{5, 1, 1, 1}, 0));
        assertEquals(1, solution.timeRequiredToBuy(new int[]{1, 9}, 0));
    }
}
