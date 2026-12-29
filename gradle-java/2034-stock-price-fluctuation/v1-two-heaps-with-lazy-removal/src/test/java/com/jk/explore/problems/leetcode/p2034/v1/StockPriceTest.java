package com.jk.explore.problems.leetcode.p2034.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class StockPriceTest {

    @Test
    void examples() {
        StockPrice s = new StockPrice();
        s.update(1, 10);
        s.update(2, 5);
        assertEquals(5, s.current());
        assertEquals(10, s.maximum());
        s.update(1, 3);
        assertEquals(5, s.maximum());
        s.update(4, 2);
        assertEquals(2, s.minimum());
        s.update(4, 5);
        s.update(2, 4);
        assertEquals(5, s.current());
        assertEquals(5, s.maximum());
        assertEquals(3, s.minimum());
    }
}
