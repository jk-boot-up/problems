package com.jk.explore.problems.leetcode.p2874.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class OrderedTripletValueTest {

    private final OrderedTripletValue solution = new OrderedTripletValue();

    @Test
    void examples() {
        assertEquals(77L, solution.maximumTripletValue(new int[]{12, 6, 1, 2, 7}));
        assertEquals(133L, solution.maximumTripletValue(new int[]{1, 10, 3, 4, 19}));
        assertEquals(0L, solution.maximumTripletValue(new int[]{1, 2, 3}));
        assertEquals(999999000000L, solution.maximumTripletValue(new int[]{1000000, 1, 1000000}));
    }
}
