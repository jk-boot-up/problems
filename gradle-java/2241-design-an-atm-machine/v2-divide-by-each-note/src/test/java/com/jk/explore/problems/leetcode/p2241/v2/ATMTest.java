package com.jk.explore.problems.leetcode.p2241.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ATMTest {

    @Test
    void examples() {
        ATM atm = new ATM();
        atm.deposit(new int[]{0, 0, 1, 2, 1});
        assertArrayEquals(new int[]{0, 0, 1, 0, 1}, atm.withdraw(600));
        atm.deposit(new int[]{0, 1, 0, 1, 1});
        assertArrayEquals(new int[]{-1}, atm.withdraw(600));
        assertArrayEquals(new int[]{0, 1, 0, 0, 1}, atm.withdraw(550));
    }
}
