package com.jk.explore.problems.leetcode.p1948.v2;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class DuplicateFolders {

    private static class Folder {
        final TreeMap<String, Folder> children = new TreeMap<>();
        int shape;
    }

    private final MyHashMap<String, Integer> shapes = new MyHashMap<>();
    private final MyHashMap<Integer, Integer> count = new MyHashMap<>();

    public List<List<String>> deleteDuplicateFolder(List<List<String>> paths) {
        Folder root = new Folder();
        for (List<String> path : paths) {
            Folder folder = root;
            for (String name : path) folder = folder.children.computeIfAbsent(name, k -> new Folder());
        }
        number(root);
        List<List<String>> kept = new ArrayList<>();
        collect(root, new ArrayList<>(), kept);
        return kept;
    }

    private void number(Folder folder) {
        if (folder.children.isEmpty()) return;
        StringBuilder key = new StringBuilder();
        for (Map.Entry<String, Folder> child : folder.children.entrySet()) {
            number(child.getValue());
            key.append(child.getKey()).append(child.getValue().shape).append('/');
        }
        shapes.putIfAbsent(key.toString(), shapes.size() + 1);
        folder.shape = shapes.get(key.toString());
        count.merge(folder.shape, 1, Integer::sum);
    }

    private void collect(Folder folder, List<String> path, List<List<String>> kept) {
        for (Map.Entry<String, Folder> child : folder.children.entrySet()) {
            if (count.getOrDefault(child.getValue().shape, 0) > 1) continue;
            path.add(child.getKey());
            kept.add(new ArrayList<>(path));
            collect(child.getValue(), path, kept);
            path.removeLast();
        }
    }
}
