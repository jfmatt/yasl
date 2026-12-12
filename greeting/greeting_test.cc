#include "greeting/greeting.pb.h"

#include "absl/strings/str_cat.h"
#include "gtest/gtest.h"

namespace yasl::greeting {
namespace {

TEST(GreetingTest, SetsMessageField) {
  Greeting greeting;
  greeting.set_message(absl::StrCat("Hello, ", "yasl!"));

  EXPECT_EQ(greeting.message(), "Hello, yasl!");
}

}  // namespace
}  // namespace yasl::greeting
