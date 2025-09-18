mobileNumber = input('Enter a mobile number: ').replace(" ", "")
prefix = mobileNumber[:4]

if len(mobileNumber) == 11 and mobileNumber.startswith("09"):

    # Smart
    if prefix in ['0913', '0914', '0920', '0921', '0928', '0929', '0930']:
        print('The network of the mobile number is Smart')

    # Talk N Text
    elif prefix in ['0909', '0910', '0911', '0912']:
        print('The network of the mobile number is TNT')

    # Sun
    elif prefix in ['0922', '0923', '0932', '0933']:
        print('The network of the mobile number is Sun')

    # Globe
    elif prefix in ['0915', '0916', '0917', '0925', '0926', '0927']:
        print('The network of the mobile number is Globe')

    # TM
    elif prefix in ['0903', '0904', '0905', '0906', '0907']:
        print('The network of the mobile number is TM')

    # Red
    elif prefix in ['0901', '0902', '0924']:
        print('The network of the mobile number is Red')

    # DITO
    elif prefix in ['0991', '0992', '0993', '0994', '0995', '0996', '0997', '0998']:
        print('The network of the mobile number is Dito')

    else:
        print('Unknown network prefix.')

else:
    print('Invalid input. Please enter an 11-digit number starting with 09.')