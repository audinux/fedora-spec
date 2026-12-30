# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-The_Elk.webp

Name: fm1-The_Elk
Version: 1.0.1
Release: 1%{?dist}
Summary: A focused cinematic string machine with lush polyphonic strings, a monophonic Bass/Perc section, and a signature stereo ensemble sound inspired by 1970s instruments.
License: MPL-2.0
URL: https://github.com/BridgeTech-Agent-Lab/the-elk
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/theelk-1.0.1.fwsc

%description
A focused cinematic string machine with lush polyphonic strings, a monophonic Bass/Perc section, and a signature stereo ensemble sound inspired by 1970s instruments.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1