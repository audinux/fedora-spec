# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-NULL_CHANNEL.webp

Name: fm1-NULL_CHANNEL
Version: 1.1
Release: 1%{?dist}
Summary: A generative vaporwave firmware: a television left on late at night. Seven channels, thirty programmes each, of slowed, washed-out music with pictures, all made on the device. Leave it and the channels change by themselves; REC catches a moment and repeats it, OCT jumps by chance.
License: GPL-3.0
URL: https://github.com/hacha/nullchannel
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nullchannel-1.1.fwsc

%description
A generative vaporwave firmware: a television left on late at night. Seven channels, thirty programmes each, of slowed, washed-out music with pictures, all made on the device. Leave it and the channels change by themselves; REC catches a moment and repeats it, OCT jumps by chance.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Wed Dec 30 2026-1