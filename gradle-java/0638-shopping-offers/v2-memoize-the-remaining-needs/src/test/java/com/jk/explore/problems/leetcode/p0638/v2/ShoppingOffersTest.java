package com.jk.explore.problems.leetcode.p0638.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class ShoppingOffersTest {

    private final ShoppingOffers solution = new ShoppingOffers();

    @Test
    void examples() {
        assertEquals(14, solution.shoppingOffers(List.of(2, 5), List.of(List.of(3, 0, 5), List.of(1, 2, 10)), List.of(3, 2)));
        assertEquals(11, solution.shoppingOffers(List.of(2, 3, 4), List.of(List.of(1, 1, 0, 4), List.of(2, 2, 1, 9)), List.of(1, 2, 1)));
        assertEquals(6, solution.shoppingOffers(List.of(3), List.of(List.of(2, 9)), List.of(2)));
    }
}
