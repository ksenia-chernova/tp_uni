#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <queue>
#include <map>
#include <cstring>
#include <sys/stat.h>
#include <memory>

struct HuffmanNode {
    uint8_t byte;
    size_t freq;
    std::shared_ptr<HuffmanNode> left;
    std::shared_ptr<HuffmanNode> right;
    
    HuffmanNode(uint8_t b, size_t f) : byte(b), freq(f), left(nullptr), right(nullptr) {}
};

struct CompareNodes {
    bool operator()(const std::shared_ptr<HuffmanNode>& a, const std::shared_ptr<HuffmanNode>& b) {
        return a->freq > b->freq;
    }
};

class BWT_Huffman_Compressor {
private:
    size_t getFileSize(const std::string& filename) {
        struct stat stat_buf;
        int rc = stat(filename.c_str(), &stat_buf);
        return rc == 0 ? stat_buf.st_size : 0;
    }

    bool bwtTransform(const std::vector<uint8_t>& input, 
                     std::vector<uint8_t>& output, int& primaryIndex) {
        if (input.empty()) {
            return false;
        }
        
        size_t n = input.size();
        
        std::vector<std::vector<uint8_t>> rotations;
        rotations.reserve(n);
        
        for (size_t i = 0; i < n; i++) {
            std::vector<uint8_t> rotation;
            rotation.reserve(n);
            for (size_t j = 0; j < n; j++) {
                rotation.push_back(input[(i + j) % n]);
            }
            rotations.push_back(rotation);
        }
        
        std::sort(rotations.begin(), rotations.end());
        
        output.resize(n);
        for (size_t i = 0; i < n; i++) {
            output[i] = rotations[i][n - 1];
            
            if (rotations[i] == input) {
                primaryIndex = i;
            }
        }
        
        return true;
    }

    bool bwtInverse(const std::vector<uint8_t>& input, 
                   std::vector<uint8_t>& output, int primaryIndex) {
        if (input.empty()) {
            return false;
        }
        
        size_t n = input.size();

        std::vector<std::vector<uint8_t>> table(n, std::vector<uint8_t>());
        
        for (size_t i = 0; i < n; i++) {
            for (size_t j = 0; j < n; j++) {
                table[j].insert(table[j].begin(), input[j]);
            }

            std::sort(table.begin(), table.end());
        }

        if (primaryIndex >= 0 && primaryIndex < n) {
            output = table[primaryIndex];
            return true;
        }
        
        return false;
    }

    bool bwtTransformEfficient(const std::vector<uint8_t>& input,
                              std::vector<uint8_t>& output, int& primaryIndex) {
        if (input.empty()) return false;
        
        size_t n = input.size();
        std::vector<int> indices(n);

        for (size_t i = 0; i < n; i++) {
            indices[i] = i;
        }

        std::sort(indices.begin(), indices.end(),
            [&](int a, int b) {
                for (size_t i = 0; i < n; i++) {
                    uint8_t charA = input[(a + i) % n];
                    uint8_t charB = input[(b + i) % n];
                    if (charA != charB) {
                        return charA < charB;
                    }
                }
                return false;
            });

        output.resize(n);
        for (size_t i = 0; i < n; i++) {
            output[i] = input[(indices[i] + n - 1) % n];
            if (indices[i] == 0) {
                primaryIndex = i;
            }
        }
        
        return true;
    }

    bool bwtInverseEfficient(const std::vector<uint8_t>& input,
                            std::vector<uint8_t>& output, int primaryIndex) {
        if (input.empty()) return false;
        
        size_t n = input.size();

        std::vector<std::pair<uint8_t, int>> pairs;
        pairs.reserve(n);
        
        for (size_t i = 0; i < n; i++) {
            pairs.emplace_back(input[i], i);
        }
        
        std::sort(pairs.begin(), pairs.end());

        std::vector<int> next(n);
        std::vector<int> count(256, 0);
        
        for (size_t i = 0; i < n; i++) {
            uint8_t c = input[i];
            for (int j = 0; j < 256; j++) {
                if (pairs[i].first == j) {
                    next[i] = pairs[i].second;
                    break;
                }
            }
        }

        output.resize(n);
        int idx = primaryIndex;
        for (size_t i = 0; i < n; i++) {
            idx = next[idx];
            output[i] = input[idx];
        }
        
        return true;
    }

public:
    void buildHuffmanTree(const std::map<uint8_t, size_t>& freqMap, 
                         std::shared_ptr<HuffmanNode>& root) {
        std::priority_queue<std::shared_ptr<HuffmanNode>, 
                          std::vector<std::shared_ptr<HuffmanNode>>, 
                          CompareNodes> pq;

        for (const auto& pair : freqMap) {
            pq.push(std::make_shared<HuffmanNode>(pair.first, pair.second));
        }

        while (pq.size() > 1) {
            auto left = pq.top(); pq.pop();
            auto right = pq.top(); pq.pop();
            
            auto parent = std::make_shared<HuffmanNode>(0, left->freq + right->freq);
            parent->left = left;
            parent->right = right;
            
            pq.push(parent);
        }
        
        root = pq.empty() ? nullptr : pq.top();
    }
    
    void generateHuffmanCodes(const std::shared_ptr<HuffmanNode>& node, 
                             const std::string& code,
                             std::map<uint8_t, std::string>& codes) {
        if (!node) return;
        
        if (!node->left && !node->right) {
            codes[node->byte] = code;
            return;
        }
        
        generateHuffmanCodes(node->left, code + "0", codes);
        generateHuffmanCodes(node->right, code + "1", codes);
    }
    
    void compressFile(const std::string& inputFile, const std::string& outputFile) {
        std::cout << "Compressing: " << inputFile << " -> " << outputFile << std::endl;
        
        size_t fileSize = getFileSize(inputFile);
        if (fileSize == 0) {
            std::cerr << "Cannot get file size or file is empty" << std::endl;
            return;
        }
        
        std::cout << "File size: " << fileSize << " bytes" << std::endl;

        const size_t CHUNK_SIZE = 512 * 1024;
        
        std::ofstream outFile(outputFile, std::ios::binary);
        if (!outFile) {
            std::cerr << "Cannot create output file" << std::endl;
            return;
        }

        outFile.write(reinterpret_cast<const char*>(&fileSize), sizeof(fileSize));
        
        std::ifstream inFile(inputFile, std::ios::binary);
        if (!inFile) {
            std::cerr << "Cannot open input file" << std::endl;
            return;
        }
        
        int chunkCount = 0;
        size_t totalOriginalSize = 0;
        size_t totalCompressedSize = 0;
        
        while (inFile) {
            std::vector<uint8_t> chunkData(CHUNK_SIZE);
            inFile.read(reinterpret_cast<char*>(chunkData.data()), CHUNK_SIZE);
            size_t bytesRead = inFile.gcount();
            
            if (bytesRead == 0) break;
            
            chunkData.resize(bytesRead);
            chunkCount++;
            
            totalOriginalSize += bytesRead;

            std::vector<uint8_t> bwtData;
            int primaryIndex = -1;
            
            if (!bwtTransformEfficient(chunkData, bwtData, primaryIndex)) {
                std::cerr << "BWT failed for chunk " << chunkCount << std::endl;
                bwtData = chunkData;
                primaryIndex = 0;
            }

            std::map<uint8_t, size_t> freqMap;
            for (uint8_t byte : bwtData) {
                freqMap[byte]++;
            }
            
            std::shared_ptr<HuffmanNode> root = nullptr;
            buildHuffmanTree(freqMap, root);

            std::map<uint8_t, std::string> huffmanCodes;
            if (root) {
                generateHuffmanCodes(root, "", huffmanCodes);
            }

            std::string encodedBits;
            for (uint8_t byte : bwtData) {
                auto it = huffmanCodes.find(byte);
                if (it != huffmanCodes.end()) {
                    encodedBits += it->second;
                }
            }

            outFile.write(reinterpret_cast<const char*>(&primaryIndex), sizeof(primaryIndex));
            outFile.write(reinterpret_cast<const char*>(&bytesRead), sizeof(bytesRead));

            size_t numCodes = huffmanCodes.size();
            outFile.write(reinterpret_cast<const char*>(&numCodes), sizeof(numCodes));
            
            for (const auto& pair : huffmanCodes) {
                outFile.write(reinterpret_cast<const char*>(&pair.first), sizeof(pair.first));
                uint16_t codeLength = pair.second.length();
                outFile.write(reinterpret_cast<const char*>(&codeLength), sizeof(codeLength));
                outFile.write(pair.second.c_str(), codeLength);
            }

            size_t bitStringSize = encodedBits.length();
            outFile.write(reinterpret_cast<const char*>(&bitStringSize), sizeof(bitStringSize));

            size_t numBytes = (bitStringSize + 7) / 8;
            std::vector<uint8_t> encodedBytes(numBytes, 0);
            
            for (size_t i = 0; i < bitStringSize; i++) {
                if (encodedBits[i] == '1') {
                    size_t byteIndex = i / 8;
                    size_t bitIndex = 7 - (i % 8);
                    encodedBytes[byteIndex] |= (1 << bitIndex);
                }
            }
            
            outFile.write(reinterpret_cast<const char*>(&numBytes), sizeof(numBytes));
            outFile.write(reinterpret_cast<const char*>(encodedBytes.data()), encodedBytes.size());
            
            totalCompressedSize += sizeof(primaryIndex) + sizeof(bytesRead) +
                                 sizeof(numCodes) + (numCodes * (sizeof(uint8_t) + sizeof(uint16_t) + 256)) +
                                 sizeof(bitStringSize) + sizeof(numBytes) + numBytes;
        }

        int endMarker = -1;
        outFile.write(reinterpret_cast<const char*>(&endMarker), sizeof(endMarker));
        
        inFile.close();
        outFile.close();

        size_t compressedSize = getFileSize(outputFile);
        double compressionRatio = (1.0 - (double)compressedSize / fileSize) * 100.0;
        
        std::cout << "Original size: " << fileSize << " bytes" << std::endl;
        std::cout << "Compressed size: " << compressedSize << " bytes" << std::endl;
        std::cout << "Compression ratio (SSR): " << compressionRatio << "%" << std::endl;
    }
    
    void decompressFile(const std::string& inputFile, const std::string& outputFile) {
        std::cout << "Decompressing: " << inputFile << " -> " << outputFile << std::endl;
        
        std::ifstream inFile(inputFile, std::ios::binary);
        if (!inFile) {
            std::cerr << "Cannot open input file" << std::endl;
            return;
        }

        size_t originalFileSize;
        inFile.read(reinterpret_cast<char*>(&originalFileSize), sizeof(originalFileSize));
        
        std::ofstream outFile(outputFile, std::ios::binary);
        if (!outFile) {
            std::cerr << "Cannot create output file" << std::endl;
            return;
        }
        
        std::cout << "Original file size: " << originalFileSize << " bytes" << std::endl;
        
        int chunkCount = 0;
        
        while (inFile) {
            int primaryIndex;
            inFile.read(reinterpret_cast<char*>(&primaryIndex), sizeof(primaryIndex));

            if (primaryIndex == -1) break;
            
            size_t originalChunkSize;
            inFile.read(reinterpret_cast<char*>(&originalChunkSize), sizeof(originalChunkSize));
            
            chunkCount++;

            size_t numCodes;
            inFile.read(reinterpret_cast<char*>(&numCodes), sizeof(numCodes));
            
            std::map<uint8_t, std::string> huffmanCodes;
            for (size_t i = 0; i < numCodes; i++) {
                uint8_t byte;
                uint16_t codeLength;
                inFile.read(reinterpret_cast<char*>(&byte), sizeof(byte));
                inFile.read(reinterpret_cast<char*>(&codeLength), sizeof(codeLength));
                
                std::string code(codeLength, ' ');
                inFile.read(&code[0], codeLength);
                huffmanCodes[byte] = code;
            }

            size_t bitStringSize, numBytes;
            inFile.read(reinterpret_cast<char*>(&bitStringSize), sizeof(bitStringSize));
            inFile.read(reinterpret_cast<char*>(&numBytes), sizeof(numBytes));
            
            std::vector<uint8_t> encodedBytes(numBytes);
            inFile.read(reinterpret_cast<char*>(encodedBytes.data()), numBytes);

            std::string decodedBits;
            decodedBits.reserve(bitStringSize);
            
            for (size_t i = 0; i < numBytes; i++) {
                for (int j = 7; j >= 0; j--) {
                    if (decodedBits.length() < bitStringSize) {
                        if (encodedBytes[i] & (1 << j)) {
                            decodedBits += '1';
                        } else {
                            decodedBits += '0';
                        }
                    }
                }
            }

            std::vector<uint8_t> bwtData;
            std::string currentCode;
            std::map<std::string, uint8_t> reverseCodes;
            
            for (const auto& pair : huffmanCodes) {
                reverseCodes[pair.second] = pair.first;
            }
            
            for (char bit : decodedBits) {
                currentCode += bit;
                auto it = reverseCodes.find(currentCode);
                if (it != reverseCodes.end()) {
                    bwtData.push_back(it->second);
                    currentCode.clear();
                }
            }

            std::vector<uint8_t> originalData;
            if (primaryIndex == 0) {
                originalData = bwtData;
            } else {
                bwtInverseEfficient(bwtData, originalData, primaryIndex);
            }

            if (originalData.size() == originalChunkSize) {
                outFile.write(reinterpret_cast<const char*>(originalData.data()), originalData.size());
            } else {
                std::cerr << "Warning: Chunk size mismatch in chunk " << chunkCount << std::endl;
                outFile.write(reinterpret_cast<const char*>(originalData.data()), originalData.size());
            }
        }
        
        inFile.close();
        outFile.close();
        
        size_t decompressedSize = getFileSize(outputFile);
        std::cout << "Decompressed size: " << decompressedSize << " bytes" << std::endl;
        
        if (decompressedSize == originalFileSize) {
            std::cout << "✓ Decompression successful - file sizes match" << std::endl;
        } else {
            std::cout << "✗ Decompression failed - file sizes don't match" << std::endl;
            std::cout << "Expected: " << originalFileSize << ", Got: " << decompressedSize << std::endl;
        }
    }
};

int main(int argc, char* argv[]) {
    if (argc != 4) {
        std::cout << "Usage: " << argv[0] << " <compress|decompress> <input_file> <output_file>" << std::endl;
        std::cout << "Example: " << argv[0] << " compress input.txt output.bwt" << std::endl;
        std::cout << "Example: " << argv[0] << " decompress output.bwt decompressed.txt" << std::endl;
        return 1;
    }
    
    std::string mode = argv[1];
    std::string inputFile = argv[2];
    std::string outputFile = argv[3];
    
    BWT_Huffman_Compressor compressor;
    
    if (mode == "compress") {
        compressor.compressFile(inputFile, outputFile);
    } else if (mode == "decompress") {
        compressor.decompressFile(inputFile, outputFile);
    } else {
        std::cerr << "Invalid mode. Use 'compress' or 'decompress'" << std::endl;
        return 1;
    }
    
    return 0;
}
