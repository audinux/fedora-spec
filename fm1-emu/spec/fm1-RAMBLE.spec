# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RAMBLE.webp

Name: fm1-RAMBLE
Version: 1.3.0
Release: 1%{?dist}
Summary: Update 1.3.0: improved workflow. Type a line, press PLAY to hear it and REC to capture it in full. Tap SEQ to chop it into a beat or OCT+ to hold a drone. All eleven offline text-to-speech voices respond to punctuation. Add drums and three synth or sample tracks.
License: MPL-2.0
URL: https://github.com/krachmaninoff/ramble-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ramble-1.3.0.fwsc

%description
Update 1.3.0: improved workflow. Type a line, press PLAY to hear it and REC to capture it in full. Tap SEQ to chop it into a beat or OCT+ to hold a drone. All eleven offline text-to-speech voices respond to punctuation. Add drums and three synth or sample tracks.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.3.0-1
- update to Sat Jan 02 2027-1