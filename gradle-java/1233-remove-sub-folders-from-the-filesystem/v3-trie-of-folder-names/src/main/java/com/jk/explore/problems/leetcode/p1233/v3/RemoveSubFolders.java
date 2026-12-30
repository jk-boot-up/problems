package com.jk.explore.problems.leetcode.p1233.v3;

import java.util.ArrayList;
import java.util.List;

public class RemoveSubFolders {

    private static class Node {
        final MyHashMap<String, Node> children = new MyHashMap<>();
        String path;
    }

    public List<String> removeSubfolders(String[] folder) {
        Node root = new Node();
        for (String f : folder) {
            Node at = root;
            for (String name : f.substring(1).split("/")) at = at.children.computeIfAbsent(name, k -> new Node());
            at.path = f;
        }
        List<String> out = new ArrayList<>();
        collect(root, out);
        return out;
    }

    private void collect(Node node, List<String> out) {
        if (node.path != null) out.add(node.path);
        else for (Node c : node.children.values()) collect(c, out);
    }
}
