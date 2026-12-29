package com.jk.explore.problems.leetcode.p1352.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ProductOfNumbersTest {

    @Test
    void examples() {
        ProductOfNumbers p = new ProductOfNumbers();
        for (int x : new int[]{3, 0, 2, 5, 4}) p.add(x);
        assertEquals(20, p.getProduct(2));
        assertEquals(40, p.getProduct(3));
        assertEquals(0, p.getProduct(4));
        p.add(8);
        assertEquals(32, p.getProduct(2));
    }
}
